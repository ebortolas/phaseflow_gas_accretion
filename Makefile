# Build PhaseFlow (with gas accretion onto the MBH) in this directory,
# using the sources of the Agama library for everything except the Fokker-Planck solver,
# whose modified version (galaxymodel_fokkerplanck.{h,cpp}) lives here.
# Usage:  make            -> builds ./phaseflow
#         make clean      -> removes object files and the executable
#         make AGAMA=/path/to/Agama   to use a different Agama tree (default: the Agama submodule)

AGAMA    ?= Agama
AGAMASRC  = $(AGAMA)/src

CXX      ?= g++
# the local directory comes first in the include path, so that the modified
# galaxymodel_fokkerplanck.h is used instead of the one in Agama
CXXFLAGS  = -O2 -march=native -fopenmp -std=c++11 -Wall -Wno-missing-field-initializers \
            -I. -I$(AGAMASRC)
LDFLAGS   = -fopenmp
LIBS      = -lgsl -lgslcblas -lm

# Agama sources needed by PhaseFlow (galaxymodel_fokkerplanck excluded: we use the local one)
AGAMA_SOURCES = actions_spherical coord cubature df_base df_spherical galaxymodel_spherical \
    math_core math_fit math_linalg math_ode math_random math_sample math_specfunc math_sphharm \
    math_spline particles_io potential_analytic potential_base potential_composite \
    potential_cylspline potential_dehnen potential_disk potential_factory potential_ferrers \
    potential_king potential_multipole potential_perfect_ellipsoid potential_spheroid \
    potential_utils utils utils_config

LOCAL_SOURCES = galaxymodel_fokkerplanck phaseflow

OBJDIR    = obj
AGAMA_OBJ = $(patsubst %,$(OBJDIR)/agama/%.o,$(AGAMA_SOURCES))
LOCAL_OBJ = $(patsubst %,$(OBJDIR)/%.o,$(LOCAL_SOURCES))

phaseflow: $(LOCAL_OBJ) $(AGAMA_OBJ)
	$(CXX) $(LDFLAGS) -o $@ $^ $(LIBS)

$(OBJDIR)/%.o: %.cpp | $(OBJDIR)
	$(CXX) $(CXXFLAGS) -MMD -MP -c $< -o $@

$(OBJDIR)/agama/%.o: $(AGAMASRC)/%.cpp | $(OBJDIR)/agama
	$(CXX) $(CXXFLAGS) -MMD -MP -c $< -o $@

$(OBJDIR) $(OBJDIR)/agama:
	mkdir -p $@

clean:
	rm -rf $(OBJDIR) phaseflow

.PHONY: clean

-include $(LOCAL_OBJ:.o=.d) $(AGAMA_OBJ:.o=.d)
